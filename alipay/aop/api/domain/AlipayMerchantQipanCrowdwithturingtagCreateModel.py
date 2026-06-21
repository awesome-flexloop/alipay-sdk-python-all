#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CrowdOperationPool import CrowdOperationPool
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantQipanCrowdwithturingtagCreateModel(AlipayModel):
    apply_channel_list: Optional[str] = None
    crowd_desc: Optional[str] = None
    crowd_id: Optional[str] = None
    crowd_name: Optional[str] = None
    crowd_pool_list: Optional[List[CrowdOperationPool]] = None
