#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HDFChronicDisease import HDFChronicDisease
from alipay.aop.api.domain.HDFConditiondesc import HDFConditiondesc
from alipay.aop.api.domain.HDFDisease import HDFDisease
from alipay.aop.api.domain.HDFDrugAllergy import HDFDrugAllergy
from alipay.aop.api.domain.HDFGestationStr import HDFGestationStr
from alipay.aop.api.domain.HDFHDFTreatmentProcess import HDFHDFTreatmentProcess
from alipay.aop.api.domain.HDFIllnessHistory import HDFIllnessHistory
from alipay.aop.api.domain.HDFMedicineCondition import HDFMedicineCondition
from alipay.aop.api.domain.HDFPatientCourseTime import HDFPatientCourseTime
from alipay.aop.api.domain.HDFRecordBase import HDFRecordBase
from alipay.aop.api.domain.HdfHospital import HdfHospital
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HDFMedicalContent(AlipayModel):
    chronic_disease: Optional[HDFChronicDisease] = None
    condition_desc: Optional[HDFConditiondesc] = None
    disease: Optional[HDFDisease] = None
    drug_allergy: Optional[List[HDFDrugAllergy]] = None
    gestation_str: Optional[List[HDFGestationStr]] = None
    hostpital: Optional[HdfHospital] = None
    illness_history: Optional[List[HDFIllnessHistory]] = None
    medicine_condition: Optional[List[HDFMedicineCondition]] = None
    patient_course_time: Optional[HDFPatientCourseTime] = None
    record_base: Optional[HDFRecordBase] = None
    treatment_process: Optional[HDFHDFTreatmentProcess] = None
