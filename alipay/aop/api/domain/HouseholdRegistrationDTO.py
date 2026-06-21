#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HouseholdRegistrationDTO(AlipayModel):
    address: Optional[str] = None
    birth_date: Optional[str] = None
    birth_place: Optional[str] = None
    blood_desc: Optional[str] = None
    career: Optional[str] = None
    city_other_addresses: Optional[str] = None
    contractor: Optional[str] = None
    data_issue: Optional[str] = None
    degree_of_education: Optional[str] = None
    former_name: Optional[str] = None
    full_name: Optional[str] = None
    height: Optional[str] = None
    household_number: Optional[str] = None
    household_type: Optional[str] = None
    id_card: Optional[str] = None
    marital_desc: Optional[str] = None
    military_desc: Optional[str] = None
    nationality: Optional[str] = None
    native_place: Optional[str] = None
    person_id: Optional[str] = None
    print_date: Optional[str] = None
    registration_date: Optional[str] = None
    relationship_desc: Optional[str] = None
    religion: Optional[str] = None
    service_location: Optional[str] = None
    sex: Optional[str] = None
    when_and_from_moved_address: Optional[str] = None
    when_and_from_moved_city: Optional[str] = None
