#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneContentCommunityOpenSecuaiQueryModel(AlipayModel):
    biz_request: Optional[str] = None
    biz_type: Optional[str] = None
    tenant_id: Optional[str] = None
