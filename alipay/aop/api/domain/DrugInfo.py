#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DrugInfo(AlipayModel):
    brand_name: Optional[str] = None
    diagnosis: Optional[str] = None
    drug_cnt: Optional[str] = None
    drug_dosform: Optional[str] = None
    drug_pic_url: Optional[str] = None
    drug_type: Optional[str] = None
    drug_unit_desc: Optional[str] = None
    ext_drug_code: Optional[str] = None
    ext_drug_name: Optional[str] = None
    generic_name: Optional[str] = None
    risk_confirm: Optional[str] = None
    risk_level: Optional[str] = None
    spec: Optional[str] = None
    usage_dosage_desc: Optional[str] = None
