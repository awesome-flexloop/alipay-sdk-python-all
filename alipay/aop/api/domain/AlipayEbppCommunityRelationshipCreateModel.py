#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CommunityRelationshipExtendField import CommunityRelationshipExtendField
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityRelationshipCreateModel(AlipayModel):
    account: Optional[str] = None
    account_type: Optional[str] = None
    allow_skip_pay: Optional[str] = None
    billkey_url: Optional[str] = None
    community_short_name: Optional[str] = None
    daily_end: Optional[str] = None
    daily_start: Optional[str] = None
    extend_field: Optional[CommunityRelationshipExtendField] = None
    out_bill_url: Optional[str] = None
    property_short_name: Optional[str] = None
    service_end: Optional[str] = None
    service_start: Optional[str] = None
    service_type: Optional[str] = None
    smid: Optional[str] = None
