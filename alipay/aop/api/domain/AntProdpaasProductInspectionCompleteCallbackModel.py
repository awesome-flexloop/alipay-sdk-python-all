#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntProdpaasProductInspectionCompleteCallbackModel(AlipayModel):
    ao_no: Optional[str] = None
    defect_reason: Optional[str] = None
    feedback_time: Optional[str] = None
    inspection_picture: Optional[str] = None
    inspection_report_attachment: Optional[str] = None
    inspection_result: Optional[str] = None
    quality_inspection_no: Optional[str] = None
    quantity: Optional[str] = None
    result_remark: Optional[str] = None
