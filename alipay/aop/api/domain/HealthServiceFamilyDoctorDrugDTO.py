#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HealthServiceFamilyDoctorDrugDTO(AlipayModel):
    catalogue_listed: Optional[str] = None
    dosage_forms: Optional[str] = None
    drug_classification: Optional[str] = None
    general_name: Optional[str] = None
    inventory: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    manufacturer_name: Optional[str] = None
    max_purchase_quantity: Optional[str] = None
    min_purchase_quantity: Optional[str] = None
    price: Optional[str] = None
    specifications: Optional[str] = None
    support_emergency_delivery: Optional[str] = None
    usage_dosage: Optional[str] = None
