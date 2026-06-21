#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CheckReport import CheckReport
from alipay.aop.api.domain.InpatientRecord import InpatientRecord
from alipay.aop.api.domain.OutpatientPrescription import OutpatientPrescription
from alipay.aop.api.domain.OutpatientRecord import OutpatientRecord
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HealthcareData(AlipayModel):
    check_report_list: Optional[List[CheckReport]] = None
    inpatient_record_list: Optional[List[InpatientRecord]] = None
    outpatient_prescription_list: Optional[List[OutpatientPrescription]] = None
    outpatient_record_list: Optional[List[OutpatientRecord]] = None
    pic_type: Optional[str] = None
    pic_url: Optional[str] = None
