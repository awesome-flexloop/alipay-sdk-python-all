#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KcpLeadsInfo import KcpLeadsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringBizMovehomeSyncModel(AlipayModel):
    leads_info_list: Optional[List[KcpLeadsInfo]] = None
    partner_id: Optional[str] = None
