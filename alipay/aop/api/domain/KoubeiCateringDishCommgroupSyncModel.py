#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KbdishCommGroupInfo import KbdishCommGroupInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishCommgroupSyncModel(AlipayModel):
    biz_type: Optional[str] = None
    kbdish_comm_group_info: Optional[KbdishCommGroupInfo] = None
    syn_type: Optional[str] = None
