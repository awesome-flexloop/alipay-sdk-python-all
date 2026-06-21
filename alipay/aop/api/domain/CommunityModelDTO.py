#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommunityModelDTO(AlipayModel):
    apartment_facilities: Optional[str] = None
    apartment_services: Optional[str] = None
    avg_price: Optional[str] = None
    business_district: Optional[str] = None
    city_code: Optional[str] = None
    closed_community: Optional[str] = None
    community_address: Optional[str] = None
    community_alias: Optional[str] = None
    community_id: Optional[str] = None
    community_img: Optional[str] = None
    community_label: Optional[str] = None
    community_name: Optional[str] = None
    community_reviews: Optional[str] = None
    community_status: Optional[str] = None
    community_type: Optional[str] = None
    community_video: Optional[str] = None
    construction_year: Optional[str] = None
    contact_person: Optional[str] = None
    contact_person_phone: Optional[str] = None
    development_company: Optional[str] = None
    district_code: Optional[str] = None
    electricity_type: Optional[str] = None
    external_id: Optional[str] = None
    floor_area_ratio: Optional[str] = None
    gas_fee: Optional[str] = None
    greenery_ratio: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    pedestrian_vehicle_separation: Optional[str] = None
    property_management_company: Optional[str] = None
    property_management_fee: Optional[str] = None
    property_right_year: Optional[str] = None
    property_type: Optional[str] = None
    province_code: Optional[str] = None
    sum_buildings: Optional[str] = None
    sum_units: Optional[str] = None
    supply_company: Optional[str] = None
    vehicle_unit_ratio: Optional[str] = None
    water_type: Optional[str] = None
