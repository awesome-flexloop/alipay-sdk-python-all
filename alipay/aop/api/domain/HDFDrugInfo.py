#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HDFDrugInfo(AlipayModel):
    approve_number: Optional[str] = None
    drug_duration: Optional[str] = None
    drug_duration_unit: Optional[str] = None
    drug_frequency: Optional[str] = None
    drug_name: Optional[str] = None
    drug_quantity: Optional[str] = None
    drug_quantity_unit: Optional[str] = None
    drug_route: Optional[str] = None
    drug_specification: Optional[str] = None
    drug_taboo: Optional[str] = None
    factory: Optional[str] = None
    once_dosage: Optional[str] = None
    once_dosage_unit: Optional[str] = None
    partner_drug_id: Optional[str] = None
    product_name: Optional[str] = None
    rx: Optional[str] = None
    take_mode: Optional[str] = None
    user_time: Optional[str] = None
