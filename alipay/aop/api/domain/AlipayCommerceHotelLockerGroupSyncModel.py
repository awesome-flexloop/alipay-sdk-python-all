#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BarLinkInfo import BarLinkInfo
from alipay.aop.api.domain.GroupConfigModelConfig import GroupConfigModelConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHotelLockerGroupSyncModel(AlipayModel):
    alipay_pid: Optional[str] = None
    app_logo: Optional[str] = None
    bar_links: Optional[List[BarLinkInfo]] = None
    config_model: Optional[GroupConfigModelConfig] = None
    mini_app_id: Optional[str] = None
    mini_app_name: Optional[str] = None
    org_group_code: Optional[str] = None
    org_group_name: Optional[str] = None
