#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SubscribeMemberInfoDTO import SubscribeMemberInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubscribeStatusApiResponse(AlipayModel):
    member_status: Optional[str] = None
    subscribe_member_info_d_t_o: Optional[SubscribeMemberInfoDTO] = None
