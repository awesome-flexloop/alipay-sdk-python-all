#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHousingApartmentAddModel(AlipayModel):
    accommodation: Optional[str] = None
    apartment_address: Optional[str] = None
    apartment_facilities: Optional[str] = None
    apartment_img: Optional[str] = None
    apartment_name: Optional[str] = None
    apartment_services: Optional[str] = None
    apartment_video: Optional[str] = None
    apartment_vr: Optional[str] = None
    bath_room: Optional[str] = None
    bed_room: Optional[str] = None
    business_district: Optional[str] = None
    city_code: Optional[str] = None
    construction_year: Optional[str] = None
    contact_person: Optional[str] = None
    contact_person_phone: Optional[str] = None
    contact_persons_photo: Optional[str] = None
    district_code: Optional[str] = None
    elevator_to_unit_ratio: Optional[str] = None
    external_id: Optional[str] = None
    floor_end: Optional[str] = None
    floor_start: Optional[str] = None
    house_label: Optional[str] = None
    house_program_id: Optional[str] = None
    house_structure: Optional[str] = None
    housing_type: Optional[str] = None
    intentional_application: Optional[str] = None
    kitchen: Optional[str] = None
    living_room: Optional[str] = None
    orientation: Optional[str] = None
    other: Optional[str] = None
    owner_id: Optional[str] = None
    owner_name: Optional[str] = None
    page: Optional[str] = None
    property_description: Optional[str] = None
    property_features: Optional[str] = None
    property_title: Optional[str] = None
    province_code: Optional[str] = None
    qualification_requirements: Optional[str] = None
    rent_end: Optional[str] = None
    rent_start: Optional[str] = None
    rent_unit: Optional[str] = None
    source_company: Optional[str] = None
    status: Optional[str] = None
    usable_area_end: Optional[str] = None
    usable_area_start: Optional[str] = None
    verification_code: Optional[str] = None
    viewing_time: Optional[str] = None
