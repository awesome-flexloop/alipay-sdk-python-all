#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHousingHouseSaleAddModel(AlipayModel):
    bath_room: Optional[str] = None
    bed_room: Optional[str] = None
    building_category: Optional[str] = None
    community_id: Optional[str] = None
    constructed_area: Optional[str] = None
    construction_year: Optional[str] = None
    contact_person: Optional[str] = None
    contact_person_phone: Optional[str] = None
    contact_persons_photo: Optional[str] = None
    current_condition_house: Optional[str] = None
    doorplate_number: Optional[str] = None
    elevator: Optional[str] = None
    elevator_to_unit_ratio: Optional[str] = None
    external_id: Optional[str] = None
    floor_level: Optional[str] = None
    floor_range: Optional[str] = None
    house_age: Optional[str] = None
    house_label: Optional[str] = None
    house_pic: Optional[str] = None
    house_program_id: Optional[str] = None
    house_structure: Optional[str] = None
    house_video: Optional[str] = None
    house_vr_url: Optional[str] = None
    housing_type: Optional[str] = None
    internal_area: Optional[str] = None
    kitchen: Optional[str] = None
    listing_date: Optional[str] = None
    living_room: Optional[str] = None
    orientation: Optional[str] = None
    other: Optional[str] = None
    owner_id: Optional[str] = None
    owner_name: Optional[str] = None
    page: Optional[str] = None
    parking_space: Optional[str] = None
    power_of_attorney: Optional[str] = None
    property_code: Optional[str] = None
    property_description: Optional[str] = None
    property_features: Optional[str] = None
    property_right_year: Optional[str] = None
    property_rights: Optional[str] = None
    property_title: Optional[str] = None
    renovation: Optional[str] = None
    source_company: Optional[str] = None
    status: Optional[str] = None
    the_only_housing: Optional[str] = None
    total_floors: Optional[str] = None
    total_price: Optional[str] = None
    unit_price: Optional[str] = None
    verification_code: Optional[str] = None
    viewing_time: Optional[str] = None
