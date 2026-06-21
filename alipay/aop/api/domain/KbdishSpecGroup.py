#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishSpecGroupDetail import KbdishSpecGroupDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishSpecGroup(AlipayModel):
    spec_detail_list: Optional[List[KbdishSpecGroupDetail]] = None
    spec_id: Optional[str] = None
    spec_name: Optional[str] = None
