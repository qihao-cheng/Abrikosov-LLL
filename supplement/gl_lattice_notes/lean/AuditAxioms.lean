-- Source declarations used for the statement audit, including diagnostic auxiliaries.
import OAI.Analysis.Triangular.Certificate.ParamActual
import OAI.Analysis.Triangular.Construction.ActualCorrection
import OAI.Analysis.Triangular.Construction.ActualInput
import OAI.Analysis.Triangular.Construction.ActualInterpolation
import OAI.Analysis.Triangular.Construction.ActualTail
import OAI.Analysis.Triangular.Construction.BlockOperators
import OAI.Analysis.Triangular.Construction.ConcreteSchur
import OAI.Analysis.Triangular.Construction.CurvatureEnvelope
import OAI.Analysis.Triangular.Construction.CurvatureSums
import OAI.Analysis.Triangular.Construction.DirectCoordinates
import OAI.Analysis.Triangular.Construction.FarCurvature
import OAI.Analysis.Triangular.Construction.FiniteAssembly
import OAI.Analysis.Triangular.Construction.FiniteProjection
import OAI.Analysis.Triangular.Construction.Normalization
import OAI.Analysis.Triangular.Construction.RepetitionOperators
import OAI.Analysis.Triangular.Construction.Schur
import OAI.Analysis.Triangular.Construction.TailCoordinates
import OAI.Analysis.Triangular.Construction.TailInterpolation
import OAI.Analysis.Triangular.GaussianMinorants
import OAI.Analysis.Triangular.Main
import OAI.Analysis.Triangular.Schwartz.FourierPair
import OAI.Analysis.Triangular.Schwartz.GaussianPair
import OAI.Analysis.Triangular.Schwartz.Regularity
import OAI.Analysis.Triangular.Signs.DeletedAccuracy
import OAI.Analysis.Triangular.Signs.ExceptionalComparison
import OAI.Analysis.Triangular.Signs.ExceptionalSign0
import OAI.Analysis.Triangular.Signs.ExceptionalSign1
import OAI.Analysis.Triangular.Signs.ExceptionalSign2
import OAI.Analysis.Triangular.Signs.ExceptionalSign3
import OAI.Analysis.Triangular.Signs.FarSigns
import OAI.Analysis.Triangular.Signs.GaussianDeleted
import OAI.Analysis.Triangular.Signs.NearSigns
import OAI.Analysis.Triangular.Signs.OrdinaryComparison
import OAI.Analysis.Triangular.Signs.Signs00
import OAI.Analysis.Triangular.Signs.Signs01
import OAI.Analysis.Triangular.Signs.Signs02
import OAI.Analysis.Triangular.Signs.Signs03
import OAI.Analysis.Triangular.Signs.Signs04
import OAI.Analysis.Triangular.Signs.Signs05
import OAI.Analysis.Triangular.Signs.Signs06
import OAI.Analysis.Triangular.Signs.Signs10
import OAI.Analysis.Triangular.Signs.Signs11
import OAI.Analysis.Triangular.Signs.Signs12
import OAI.Analysis.Triangular.Signs.Signs13
import OAI.Analysis.Triangular.Signs.Signs14
import OAI.Analysis.Triangular.Signs.Signs15
import OAI.Analysis.Triangular.Signs.Signs16
import OAI.Analysis.Triangular.Signs.SineGlobal
import OAI.Analysis.Triangular.Taylor.FiniteTaylorError
import OAI.Analysis.Triangular.Taylor.WaveFunction

#print axioms OAI.AtomicTriangular.sharp_gaussian_minorants
#print axioms OAI.AtomicTriangular.realFourier_gaussian
#print axioms OAI.AtomicTriangular.largeGaussianPair
#print axioms OAI.AtomicTriangular.reciprocalGaussianPair
#print axioms OAI.AtomicTriangular.sharp_gaussian_minorants_atomic
#print axioms OAI.AtomicTriangular.sharp_gaussian_minorants_with_construction
#print axioms OAI.AtomicTriangular.Construction.gaussianZ_bounds
#print axioms OAI.AtomicTriangular.Construction.actualParameter_mem
#print axioms OAI.AtomicTriangular.Construction.pairSchwartz_radialJ
#print axioms OAI.AtomicTriangular.Construction.normalizingDen_pos
#print axioms OAI.AtomicTriangular.Construction.actualSchwartz_apply
#print axioms OAI.AtomicTriangular.Construction.actualSchwartz_fourier
#print axioms OAI.AtomicTriangular.Construction.gaussian_normalization
#print axioms OAI.AtomicTriangular.Construction.actualSchwartz_signs
#print axioms OAI.AtomicTriangular.Construction.actualSchwartz_node
#print axioms OAI.AtomicTriangular.Construction.negativeJet_injective
#print axioms OAI.AtomicTriangular.Construction.actual_interpolation
#print axioms OAI.AtomicTriangular.Construction.near_exceptional_deleted
#print axioms OAI.AtomicTriangular.Construction.near_deleted
#print axioms OAI.AtomicTriangular.Construction.nearCell_signs
#print axioms OAI.AtomicTriangular.Construction.near_cell_cover
#print axioms OAI.AtomicTriangular.Construction.near_signs
#print axioms OAI.AtomicTriangular.Construction.near_positive_polynomial
#print axioms OAI.AtomicTriangular.Construction.near_negative_polynomial
#print axioms OAI.AtomicTriangular.Construction.gaussian_ordinary_lower
#print axioms OAI.AtomicTriangular.Construction.near_positive_deleted
#print axioms OAI.AtomicTriangular.Construction.near_ordinary_deleted
#print axioms OAI.AtomicTriangular.Construction.exceptional_adjusted_nonneg
#print axioms OAI.AtomicTriangular.Construction.exceptional_rational_comparison
#print axioms OAI.AtomicTriangular.Construction.gaussian_deleted_right
#print axioms OAI.AtomicTriangular.Construction.gaussian_deleted_nonneg
#print axioms OAI.AtomicTriangular.Construction.near_error_arithmetic
#print axioms OAI.AtomicTriangular.Construction.deleted_accuracy
#print axioms OAI.AtomicTriangular.Construction.finiteTaylor_error
#print axioms OAI.AtomicTriangular.Construction.deletedSecond_identity
#print axioms OAI.AtomicTriangular.Construction.actualJ0_jets
#print axioms OAI.AtomicTriangular.Construction.farK
#print axioms OAI.AtomicTriangular.Construction.actualJ0_deleted
#print axioms OAI.AtomicTriangular.Construction.far_signs_of_barrier
#print axioms OAI.AtomicTriangular.Construction.middle_signs
#print axioms OAI.AtomicTriangular.Construction.later_signs
#print axioms OAI.AtomicTriangular.Construction.global_signs
#print axioms OAI.AtomicTriangular.Construction.realP_local_strict
#print axioms OAI.AtomicTriangular.Construction.realP_far_lower
#print axioms OAI.AtomicTriangular.Construction.realP_middle_lower
#print axioms OAI.AtomicTriangular.Construction.rawConstantCurvature_antitone
#print axioms OAI.AtomicTriangular.Construction.transformedP_curvature
#print axioms OAI.AtomicTriangular.Construction.actualJ_decompose
#print axioms OAI.AtomicTriangular.Construction.actualJ0_curvature
#print axioms OAI.AtomicTriangular.FiniteCertificate.curvatureConstant0_bound
#print axioms OAI.AtomicTriangular.Construction.pairJ_curvature
#print axioms OAI.AtomicTriangular.Schur.neumann_equation
#print axioms OAI.AtomicTriangular.Schur.neumann_norm
#print axioms OAI.AtomicTriangular.Schur.solution_equations
#print axioms OAI.AtomicTriangular.Construction.Boperator_norm
#print axioms OAI.AtomicTriangular.Construction.Coperator_norm
#print axioms OAI.AtomicTriangular.Construction.Doperator_norm
#print axioms OAI.AtomicTriangular.Construction.Lplus_norm
#print axioms OAI.AtomicTriangular.Construction.Lminus_norm
#print axioms OAI.AtomicTriangular.Construction.Lplus_left_inverse
#print axioms OAI.AtomicTriangular.Construction.Lminus_left_inverse
#print axioms OAI.AtomicTriangular.Construction.AC_bound
#print axioms OAI.AtomicTriangular.Construction.AC_all_bound
#print axioms OAI.AtomicTriangular.Construction.splitOperator_norm
#print axioms OAI.AtomicTriangular.Construction.splitQ_lt
#print axioms OAI.AtomicTriangular.Construction.correctionTail_equation
#print axioms OAI.AtomicTriangular.Construction.correctionTail_norm
#print axioms OAI.AtomicTriangular.Construction.correctionFinite_norm
#print axioms OAI.AtomicTriangular.Construction.coefficientInput
#print axioms OAI.AtomicTriangular.Construction.extendFiniteError
#print axioms OAI.AtomicTriangular.Construction.extendFiniteError_norm
#print axioms OAI.AtomicTriangular.Construction.actualTrigonometric_norm
#print axioms OAI.AtomicTriangular.Construction.correctionFinite_plus
#print axioms OAI.AtomicTriangular.Construction.correctionFinite_minus
#print axioms OAI.AtomicTriangular.Construction.actualTail_norm
#print axioms OAI.AtomicTriangular.Construction.actualFiniteError_norm
#print axioms OAI.AtomicTriangular.Construction.CallOperator_extend
#print axioms OAI.AtomicTriangular.Construction.AallOperator_extend
#print axioms OAI.AtomicTriangular.Construction.inputJJet_row_direct_negative
#print axioms OAI.AtomicTriangular.Construction.finiteRow_sum
#print axioms OAI.AtomicTriangular.Construction.inputJJet_row_transformed
#print axioms OAI.AtomicTriangular.Construction.inputJJet_tail_direct_negative
#print axioms OAI.AtomicTriangular.Construction.inputJJet_tail_transformed
#print axioms OAI.AtomicTriangular.Construction.pairJJet_negative
#print axioms OAI.AtomicTriangular.Construction.negativeJet_re
#print axioms OAI.AtomicTriangular.Construction.Q_node_ne
#print axioms OAI.AtomicTriangular.Construction.inputSchwartz
#print axioms OAI.AtomicTriangular.Construction.inputSchwartz_apply
#print axioms OAI.AtomicTriangular.Construction.pairSchwartz
#print axioms OAI.AtomicTriangular.Construction.pairSchwartz_radial
#print axioms OAI.AtomicTriangular.Construction.pairSchwartz_fourier
#print axioms OAI.AtomicTriangular.Construction.pairJJet_iterated
#print axioms OAI.AtomicTriangular.Construction.pairJ_contDiff
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_0_0_0
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_0_1_0
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_0_1_1
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_0_2_0
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_0_2_1
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_0_3_0
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_0_3_1
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_0_4_0
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_0_4_1
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_0_5_0
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_0_5_1
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_0_6_0
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_0_6_1
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_1_0_0
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_1_0_1
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_1_1_0
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_1_1_1
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_1_2_0
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_1_2_1
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_1_3_0
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_1_3_1
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_1_4_0
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_1_4_1
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_1_5_0
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_1_5_1
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_1_6_0
#print axioms OAI.AtomicTriangular.FiniteCertificate.ordinary_sign_1_6_1
#print axioms OAI.AtomicTriangular.FiniteCertificate.exceptional_sign_0
#print axioms OAI.AtomicTriangular.FiniteCertificate.exceptional_sign_1
#print axioms OAI.AtomicTriangular.FiniteCertificate.exceptional_sign_2
#print axioms OAI.AtomicTriangular.FiniteCertificate.exceptional_sign_3
