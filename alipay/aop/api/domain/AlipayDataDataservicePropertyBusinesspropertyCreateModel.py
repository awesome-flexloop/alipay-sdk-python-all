#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataservicePropertyBusinesspropertyCreateModel(AlipayModel):
    biz_owner_id: Optional[str] = None
    business_profile_category_id: Optional[str] = None
    business_profile_id: Optional[str] = None
    column_name: Optional[str] = None
    column_type: Optional[str] = None
    creator_id: Optional[str] = None
    data_owner_id: Optional[str] = None
    data_type: Optional[str] = None
    enum_id: Optional[str] = None
    personality_info: Optional[str] = None
    physical_type: Optional[str] = None
    primary_key: Optional[str] = None
    proc_type: Optional[str] = None
    property_desc: Optional[str] = None
    propery_name: Optional[str] = None
    quality_owner_id: Optional[str] = None
    source_channel: Optional[str] = None
    table_guid: Optional[str] = None
