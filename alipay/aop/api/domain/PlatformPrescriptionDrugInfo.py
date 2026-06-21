#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PlatformPrescriptionDrugInfo(AlipayModel):
    comments: Optional[str] = None
    dosage_form: Optional[str] = None
    drug_generic_name: Optional[str] = None
    drug_id: Optional[str] = None
    drug_name: Optional[str] = None
    drug_url: Optional[str] = None
    instructions: Optional[str] = None
    medicine_quantity: Optional[str] = None
    spec: Optional[str] = None
