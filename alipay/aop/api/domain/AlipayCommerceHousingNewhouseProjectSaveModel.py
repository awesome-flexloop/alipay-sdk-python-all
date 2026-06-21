#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHousingNewhouseProjectSaveModel(AlipayModel):
    address: Optional[str] = None
    alias: Optional[str] = None
    avg_price: Optional[str] = None
    business_district: Optional[str] = None
    city_code: Optional[str] = None
    contact_person: Optional[str] = None
    contact_person_phone: Optional[str] = None
    cover_area: Optional[str] = None
    development_company: Optional[str] = None
    district_code: Optional[str] = None
    estate_project_img: Optional[str] = None
    estate_project_label: Optional[str] = None
    estate_project_video: Optional[str] = None
    external_id: Optional[str] = None
    floor_area_ratio: Optional[str] = None
    greenery_ratio: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    name: Optional[str] = None
    presale_certificate: Optional[str] = None
    property_management_fee: Optional[str] = None
    property_right_year: Optional[str] = None
    property_type: Optional[str] = None
    province_code: Optional[str] = None
    renovation: Optional[str] = None
    sale_address: Optional[str] = None
    sale_status: Optional[str] = None
    status: Optional[str] = None
    sum_buildings: Optional[str] = None
    sum_units: Optional[str] = None
    supply_company: Optional[str] = None
    vehicle_unit_ratio: Optional[str] = None
