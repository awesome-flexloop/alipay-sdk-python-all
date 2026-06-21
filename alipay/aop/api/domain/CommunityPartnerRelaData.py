#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommunityPartnerRelaData(AlipayModel):
    biz_data: Optional[str] = None
    rela_type: Optional[str] = None
    source_id: Optional[str] = None
    target_id: Optional[str] = None
