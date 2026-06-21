#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePropertyVideocallRoomCreateModel(AlipayModel):
    device_id: Optional[str] = None
    out_community_id: Optional[str] = None
    owner_id: Optional[str] = None
    type_list: Optional[str] = None
    visitor_id: Optional[str] = None
