#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicineAccessQualification import MedicineAccessQualification
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicineSpu(AlipayModel):
    administration_method: Optional[str] = None
    adverse_reactions: Optional[str] = None
    applicable_age: Optional[str] = None
    application_scope: Optional[str] = None
    approval_number: Optional[str] = None
    brand_name: Optional[str] = None
    classification: Optional[str] = None
    common_name: Optional[str] = None
    contraindications: Optional[str] = None
    device_common_name: Optional[str] = None
    device_spec: Optional[str] = None
    dosage_from: Optional[str] = None
    efficacies: Optional[str] = None
    mah: Optional[str] = None
    main_access_qualification: Optional[MedicineAccessQualification] = None
    main_category: Optional[str] = None
    main_image: Optional[str] = None
    main_ingredients: Optional[str] = None
    management_category: Optional[str] = None
    manufacturer_name: Optional[str] = None
    measurement_unit: Optional[str] = None
    origin_label: Optional[str] = None
    origin_place: Optional[str] = None
    other_access_qualifications: Optional[List[MedicineAccessQualification]] = None
    other_images: Optional[str] = None
    physical_properties: Optional[str] = None
    precautions: Optional[str] = None
    product_category: Optional[str] = None
    product_code: Optional[str] = None
    production_license_number: Optional[str] = None
    regulatory_classification: Optional[str] = None
    shelf_life: Optional[str] = None
    specification: Optional[str] = None
    storage_conditions: Optional[str] = None
    structure_composition: Optional[str] = None
    sub_brand_name: Optional[str] = None
    suitable_population: Optional[str] = None
    therapeutic_efficacy: Optional[str] = None
    trademark_name: Optional[str] = None
    unsuitable_population: Optional[str] = None
    upc: Optional[str] = None
    usage_method_amount: Optional[str] = None
