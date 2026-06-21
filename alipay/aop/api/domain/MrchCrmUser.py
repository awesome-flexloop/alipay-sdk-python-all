#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MrchCrmUserTagInfo import MrchCrmUserTagInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MrchCrmUser(AlipayModel):
    encrypt_identity_id: Optional[str] = None
    encrypt_identity_type: Optional[str] = None
    tag_list: Optional[List[MrchCrmUserTagInfo]] = None
