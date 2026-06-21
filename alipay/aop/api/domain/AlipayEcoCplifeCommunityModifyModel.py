#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCplifeCommunityModifyModel(AlipayModel):
    associated_pois: Optional[str] = None
    city_code: Optional[str] = None
    community_address: Optional[str] = None
    community_id: Optional[str] = None
    community_locations: Optional[str] = None
    community_name: Optional[str] = None
    district_code: Optional[str] = None
    hotline: Optional[str] = None
    out_community_id: Optional[str] = None
    province_code: Optional[str] = None
