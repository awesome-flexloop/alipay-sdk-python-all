#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AreaAddressInfo import AreaAddressInfo
from alipay.aop.api.domain.CommunityBasicInfo import CommunityBasicInfo
from alipay.aop.api.domain.CommunityPicInfo import CommunityPicInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentRoomCommunityInfo(AlipayModel):
    area_address_info: Optional[AreaAddressInfo] = None
    community_basic_info: Optional[CommunityBasicInfo] = None
    community_equipment_info: Optional[str] = None
    community_introduce: Optional[str] = None
    community_name: Optional[str] = None
    community_pic_info: Optional[CommunityPicInfo] = None
