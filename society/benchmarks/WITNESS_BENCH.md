# Benchmark witness — 2026-12-19T06:15:30Z

- ok_all: `True`
- aggregate_score: `0.8979`
- delta_vs_previous: `-0.0005`

- `fft_microbench` ok=True score=1.0 err=1.0255547068925031e-10 s=0.001088 impl=fft_impl_cooley_tukey_iter_v1_slow0
- `fft_stress_microbench` ok=True score=0.7625 err=1.0140415624166922e-09 s=0.005294 impl=fft_impl_cooley_tukey_iter_v1_slow0
- `autodiff_microbench` ok=True score=1.0 err=6.47925602059729e-11 s=6.8e-05 impl=autodiff_reverse_tape_v1
- `lemma_microbench` ok=True score=0.8583 err=0.0 s=6.48969 impl=lemma_impl_v2_basic10_hard187
- `kinematics_microbench` ok=True score=0.8688 err=0.0 s=8.5e-05 impl=kinematics_impl_v1_enabled5

