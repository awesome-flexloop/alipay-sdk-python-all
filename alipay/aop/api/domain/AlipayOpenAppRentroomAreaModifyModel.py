#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentRoomApartmentInfo import RentRoomApartmentInfo
from alipay.aop.api.domain.RentRoomCommunityInfo import RentRoomCommunityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppRentroomAreaModifyModel(AlipayModel):
    apartment_info: Optional[RentRoomApartmentInfo] = None
    area_id: Optional[str] = None
    area_type: Optional[str] = None
    community_info: Optional[RentRoomCommunityInfo] = None
    out_area_id: Optional[str] = None
