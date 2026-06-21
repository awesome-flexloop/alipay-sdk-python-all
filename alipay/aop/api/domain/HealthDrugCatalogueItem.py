#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HealthDrugCatalogueItem(AlipayModel):
    catalogue_listed: Optional[str] = None
    dosage_forms: Optional[str] = None
    drug_classification: Optional[str] = None
    drug_type: Optional[str] = None
    general_name: Optional[str] = None
    image: Optional[str] = None
    inventory: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    manufacturer_name: Optional[str] = None
    max_purchase_quantity: Optional[str] = None
    min_purchase_quantity: Optional[str] = None
    national_medicine_permission_no: Optional[str] = None
    not_purchase_reason_desc: Optional[str] = None
    price: Optional[str] = None
    price_level: Optional[str] = None
    specifications: Optional[str] = None
    support_emergency_delivery: Optional[str] = None
    usage_dosage: Optional[str] = None
