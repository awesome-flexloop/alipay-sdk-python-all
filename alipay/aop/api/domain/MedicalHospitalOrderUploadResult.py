#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalHospitalOrderUploadResult(AlipayModel):
    order_id_list: Optional[str] = None
    out_biz_no: Optional[str] = None
    trace_id: Optional[str] = None
