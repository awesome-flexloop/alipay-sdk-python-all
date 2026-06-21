#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CommunityPropertyCompany import CommunityPropertyCompany
from alipay.aop.api.domain.CommunityService import CommunityService
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityThirdpartycommunityCreateModel(AlipayModel):
    address: Optional[str] = None
    address_memo: Optional[str] = None
    alias: Optional[str] = None
    city: Optional[str] = None
    community_adcode: Optional[str] = None
    community_adcode_name: Optional[str] = None
    community_property_company: Optional[CommunityPropertyCompany] = None
    community_service: Optional[List[CommunityService]] = None
    county: Optional[str] = None
    county_name: Optional[str] = None
    hot_line: Optional[str] = None
    hot_line_end: Optional[str] = None
    hot_line_start: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    name: Optional[str] = None
    out_community_id: Optional[str] = None
    province: Optional[str] = None
    street_adcode: Optional[str] = None
    street_adcode_name: Optional[str] = None
    support_type: Optional[str] = None
    verify_type: Optional[str] = None
