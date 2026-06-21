#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PersonalityInfoDTO import PersonalityInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessPropertyDTO(AlipayModel):
    biz_owner_id: Optional[str] = None
    business_profile_id: Optional[str] = None
    business_property_id: Optional[str] = None
    column_name: Optional[str] = None
    column_type: Optional[str] = None
    creator_id: Optional[str] = None
    data_owner_id: Optional[str] = None
    english_name: Optional[str] = None
    personality_info: Optional[List[PersonalityInfoDTO]] = None
    property_desc: Optional[str] = None
    propery_name: Optional[str] = None
    quality_owner_id: Optional[str] = None
    stauts: Optional[str] = None
    table_guid: Optional[str] = None
