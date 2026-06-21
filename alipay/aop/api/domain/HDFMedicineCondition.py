#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HDFMedicineCondition(AlipayModel):
    medicine_desc: Optional[str] = None
    medicine_name: Optional[str] = None
    patient_attachment_ids: Optional[str] = None
