#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExternalPoiInfo import ExternalPoiInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityCommunityinfoCreateModel(AlipayModel):
    alias: Optional[str] = None
    city: Optional[str] = None
    community_adcode: Optional[str] = None
    community_adcode_name: Optional[str] = None
    community_short_name: Optional[str] = None
    county: Optional[str] = None
    county_name: Optional[str] = None
    hot_line: Optional[str] = None
    hot_line_end: Optional[str] = None
    hot_line_start: Optional[str] = None
    name: Optional[str] = None
    out_community_id: Optional[str] = None
    pois: Optional[List[ExternalPoiInfo]] = None
    province: Optional[str] = None
    street_adcode: Optional[str] = None
    street_adcode_name: Optional[str] = None
    support_type: Optional[str] = None
    verify_type: Optional[str] = None
