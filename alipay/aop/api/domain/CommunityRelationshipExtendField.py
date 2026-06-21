#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommunityRelationshipExtendField(AlipayModel):
    external_billkey_query_flag: Optional[str] = None
