#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubscribeMemberInfoDTO(AlipayModel):
    expired_date: Optional[str] = None
    left_times: Optional[str] = None
    subscribe_date: Optional[str] = None
    subscribe_package_id: Optional[str] = None
    subscribe_package_type: Optional[str] = None
    subscribe_times: Optional[str] = None
