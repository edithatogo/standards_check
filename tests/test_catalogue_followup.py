import pytest

from research.catalogue.followup import role, paired, validate_folds


def test_context_roles_do_not_turn_development_method_into_target():
    assert role('Guideline for reporting clinical trials: a systematic review', 24, 39) == 'target_candidate'
    s = 'Reporting guideline for clinical trials developed using a systematic review'
    i = s.index('systematic review')
    assert role(s, i, i + len('systematic review')) == 'development_candidate'
    s = 'A systematic review of reporting guidelines for clinical trials'
    i = s.index('systematic review')
    assert role(s, i, i + len('systematic review')) == 'unresolved'
    s = 'Guidelines for reporting clinical trials except non-randomized trials'
    i = s.index('non-randomized')
    assert role(s, i, len(s)) == 'unresolved'
    with pytest.raises(ValueError):
        role('abc', 1, 4)


def test_fold_rejects_family_leak_and_missing_ids():
    rows = [dict(id='a', title='X', acronym='CONSORT'), dict(id='b', title='Y', acronym='CONSORT'), dict(id='c', title='Z')]
    with pytest.raises(ValueError, match='group'):
        validate_folds(rows, [['a'], ['b', 'c']])
    with pytest.raises(ValueError, match='coverage'):
        validate_folds(rows, [['a','b']])
    assert len(validate_folds(rows, [['a','b'],['c']])) == 2


def test_paired_positive_gains_losses_and_unknown():
    a = [{'id':'a','gold':['x','y'],'ranking':['x']},{'id':'b','gold':[],'ranking':['y']}]
    b = [{'id':'a','gold':['x','y'],'ranking':['y']},{'id':'b','gold':[],'ranking':[]}]
    assert paired(a,b) == {'shared':0,'gains':1,'losses':1,'missed_both':0}
    with pytest.raises(ValueError,match='identity'):
        paired(a,b[:1])


def test_dense_matrix_rejects_zero_nonfinite_and_wrong_coverage():
    from research.catalogue.followup import embed_titles
    rows = [{'id':'a','title':'A'}, {'id':'b','title':'B'}, {'id':'z'}]
    seen = []
    def fake(s):
        seen.append(s)
        return [1., 2.] if s == 'A' else [2., 1.]
    vectors, receipt = embed_titles(rows, fake, 2)
    assert seen == ['A','B'] and vectors.shape == (2,2) and receipt['requests'] == 2
    assert receipt['ids'] == ['a','b']
    for invalid in ([0.,0.],[1.,float('nan')],[1.]):
        with pytest.raises(ValueError,match='embedding'):
            embed_titles(rows, lambda _: invalid, 2)


def test_fixed_assignment_conserves_fold_ids():
    from research.catalogue.followup import decode_fold_assignment
    rows = [dict(id='a', title='X'),dict(id='b', title='Y'),dict(id='c', title='Z')]
    assert decode_fold_assignment(rows,'010',2) == [['a','c'],['b']]
    for bad in ('01','012','000'):
        with pytest.raises(ValueError,match='assignment'):
            decode_fold_assignment(rows,bad,2)



def synthetic_catalogue():
    """Two synthetic labels, one unknown label and one missing title."""
    rows = [
        dict(id='a', title='Reporting randomized trials', study_types=['Trial']),
        dict(id='b', title='Guidelines for cohort studies', study_types=['Cohort']),
        dict(id='c', title='Randomized trials reporting', study_types=['Trial']),
        dict(id='d', title='Cohort studies reporting', study_types=['Cohort']),
        dict(id='e', study_types=['Trial']),
        dict(id='f', title='Unclassified reporting guidance',
             study_types=['No study design specified']),
    ]
    for row in rows:
        row['clinical_areas'] = []
        row['report_sections'] = ['Methods'] if row['id'] != 'f' else []
    return dict(source_revision='synthetic-only', published_count=len(rows),
                guidelines=list(reversed(rows)))


def test_matched_cells_conserve_ids_unknowns_and_missing_title():
    import numpy as np
    from research.catalogue.followup import FACETS, METHODS, run

    catalogue = synthetic_catalogue()
    folds = [['a', 'b', 'f'], ['c', 'd']]
    dense = np.array([[1., 0.], [0., 1.], [1., 0.], [0., 1.], [1., 1.]])
    result = run(catalogue, folds, dense={'synthetic': dense})
    assert result['directory_entries'] == 6 and result['titles'] == 5
    assert result['fold_ids'] == folds
    assert set(result['arms']) == {
        f'{representation}/{method}'
        for representation in ('word-tfidf', 'char-tfidf', 'synthetic')
        for method in METHODS
    }
    for arm in result['arms'].values():
        assert len(arm['dimensions']) == 2
        for facet in FACETS:
            panel = arm['facets'][facet]
            rows = panel['rows']
            assert [row['id'] for row in rows] == list('abcdef')
            assert rows[4]['ranking'] == []
            assert rows[5]['gold'] == []
            assert panel['metrics']['eligible'] + panel['metrics']['unknown'] == 6
        assert all(row['ranking'] == [] for row in arm['facets']['clinical_areas']['rows'])
        assert arm['facets']['study_types']['metrics']['positives'] == 5
        assert arm['facets']['study_types']['metrics']['unknown'] == 1
        paired_counts = arm['facets']['study_types']['paired_vs_incumbent_at_3']
        assert sum(paired_counts.values()) == 5
    for method in METHODS:
        study = result['arms'][f'synthetic/{method}']['facets']['study_types']
        assert study['metrics']['hits_at_3'] == 4
        assert study['metrics']['no_rank'] == 1


def test_classifier_filters_unknowns_handles_constant_labels_and_sparse_inputs():
    import numpy as np
    from scipy.sparse import csr_matrix
    from research.catalogue.followup import METHODS, fit_predict

    train = np.array([[1., 0.], [0., 1.], [1., 1.]])
    test = np.array([[1., 0.], [0., 1.]])
    for method in METHODS:
        assert fit_predict(train, test, [[], [], []], method) == [[], []]
        assert fit_predict(train, test, [['shared'], ['shared'], []], method) == [
            ['shared'], ['shared']
        ]
    assert fit_predict(csr_matrix(train), csr_matrix(test), [['A'], ['B'], []], 'knn') == [
        ['A'], ['B']
    ]
    with pytest.raises(ValueError, match='classifier input'):
        fit_predict(train, test, [['A']], 'knn')
    with pytest.raises(ValueError, match='classifier input'):
        fit_predict(train, test, [[], [], []], 'unsupported')


def test_end_to_end_rejects_invalid_identity_and_dense_inputs():
    import copy
    import numpy as np
    from research.catalogue.followup import run

    catalogue = synthetic_catalogue()
    folds = [['a', 'b', 'f'], ['c', 'd']]
    bad = copy.deepcopy(catalogue)
    bad['published_count'] += 1
    with pytest.raises(ValueError, match='catalogue identity'):
        run(bad, folds)
    bad = copy.deepcopy(catalogue)
    bad['guidelines'][-1] = bad['guidelines'][0]
    with pytest.raises(ValueError, match='catalogue identity'):
        run(bad, folds)
    with pytest.raises(ValueError, match='reserved representation'):
        run(catalogue, folds, dense={'char-tfidf': np.ones((5, 2))})
    for vectors in (np.ones(5), np.ones((4, 2)), np.zeros((5, 2)),
                    np.full((5, 2), np.nan), np.full((5, 2), np.inf)):
        with pytest.raises(ValueError, match='embedding matrix'):
            run(catalogue, folds, dense={'synthetic': vectors})


def test_role_audit_keeps_development_and_unknown_candidates_held():
    from research.catalogue.followup import role_audit

    terms = [dict(id='trial', aliases=['clinical trials'], category='Trial')]
    rows = [
        dict(id='a', title='Guidelines for clinical trials', study_types=[]),
        dict(id='b', title='Guidance developed using clinical trials', study_types=[]),
        dict(id='c', title='Guidance without clinical trials', study_types=[]),
        dict(id='d', title='Guidelines for clinical trials', study_types=['Trial']),
        dict(id='e'),
    ]
    audit = role_audit(rows, terms)
    assert audit['mentions'] == 4
    assert audit['roles'] == {
        'target_candidate': 2, 'development_candidate': 1, 'unresolved': 1
    }
    assert audit['novel_direct_category_pairs'] == 3
    assert audit['novel_direct_pairs_with_target_cue'] == 1
    assert [row['id'] for row in audit['rows']] == list('abcd')


def test_fold_validation_rejects_empty_and_full_test_partitions():
    rows = [dict(id='a', title='Alpha'), dict(id='b', title='Beta')]
    for folds in ([[], ['a', 'b']], [['a', 'b']]):
        with pytest.raises(ValueError, match='training/test fold'):
            validate_folds(rows, folds)


def test_embedding_rejects_empty_and_duplicate_identity():
    from research.catalogue.followup import embed_titles

    for rows in ([], [dict(id='a')], [dict(id='a', title='A'), dict(id='a', title='B')]):
        with pytest.raises(ValueError, match='embedding identity'):
            embed_titles(rows, lambda _: [1., 2.], 2)


def test_catalogue_reader_enforces_exact_member_and_archive_bytes(tmp_path, monkeypatch):
    import hashlib
    import json
    import zipfile
    from research.catalogue import followup

    catalogue = synthetic_catalogue()
    raw = json.dumps(catalogue).encode()
    member = tmp_path / 'catalogue.json'
    member.write_bytes(raw)
    with pytest.raises(ValueError, match='catalogue bytes differ'):
        followup.read_catalogue(member, member=True)
    monkeypatch.setattr(followup, 'MEMBER_SHA', hashlib.sha256(raw).hexdigest())
    assert followup.read_catalogue(member, member=True) == catalogue
    archive = tmp_path / 'catalogue.zip'
    with zipfile.ZipFile(archive, 'w') as z:
        z.writestr('equator-catalogue.json', raw)
    with pytest.raises(ValueError, match='catalogue bytes differ'):
        followup.read_catalogue(archive)
    monkeypatch.setattr(followup, 'ARCHIVE_SHA', hashlib.sha256(archive.read_bytes()).hexdigest())
    assert followup.read_catalogue(archive) == catalogue


def test_cli_preserves_hash_bound_receipt_and_rejects_stale_inputs(tmp_path, monkeypatch):
    import hashlib
    import json
    from research.catalogue import followup

    catalogue = tmp_path / 'catalogue.json'
    catalogue.write_text(json.dumps(synthetic_catalogue()))
    terms = tmp_path / 'terms.json'
    terms.write_text(json.dumps({'terms': [
        dict(id='trial', aliases=['randomized trials'], category='Trial')
    ]}))
    member_hash = hashlib.sha256(catalogue.read_bytes()).hexdigest()
    monkeypatch.setattr(followup, 'MEMBER_SHA', member_hash)
    monkeypatch.setattr(followup, 'TERMS_SHA', hashlib.sha256(terms.read_bytes()).hexdigest())
    monkeypatch.setattr(followup, 'PREVIOUS_SHA', '0' * 64)
    monkeypatch.setattr(followup, 'FOLD_ASSIGNMENT', '01234')
    folds = tmp_path / 'folds.json'
    folds.write_text(json.dumps({
        'catalogue_sha256': member_hash,
        'previous_report_sha256': '0' * 64,
        'test_ids': [[identity] for identity in 'abcdf'],
    }, indent=2) + '\n')
    monkeypatch.setattr(followup, 'FOLDS_SHA', hashlib.sha256(folds.read_bytes()).hexdigest())
    output = tmp_path / 'result.json'
    argv = ['followup', '--catalogue', str(catalogue), '--member',
            '--terms', str(terms), '--folds', str(folds), '--output', str(output)]
    monkeypatch.setattr('sys.argv', argv)
    followup.main()
    receipt = json.loads(output.read_text())
    assert receipt['embedding'] is None
    assert receipt['directory_entries'] == 6 and len(receipt['arms']) == 6
    assert receipt['fold_ids'] == [[identity] for identity in 'abcdf']
    assert receipt['catalogue_sha256'] == member_hash
    assert receipt['folds_sha256'] == hashlib.sha256(folds.read_bytes()).hexdigest()
    assert receipt['terms_sha256'] == hashlib.sha256(terms.read_bytes()).hexdigest()
    assert len(receipt['implementation_sha256']) == 64
    original = output.read_bytes()
    folds.write_text('{}')
    with pytest.raises(ValueError, match='fold source mismatch'):
        followup.main()
    assert output.read_bytes() == original
    terms.write_text('{}')
    with pytest.raises(ValueError, match='descriptor projection digest'):
        followup.main()
    monkeypatch.setattr(followup, 'FOLDS_SHA', 'f' * 64)
    with pytest.raises(ValueError, match='retained fold identity'):
        followup.fold_inventory(synthetic_catalogue())
