#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradePeerpayprodRelationCreateModel(AlipayModel):
    aliapy_related_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    relation_name: Optional[str] = None
    relation_type: Optional[str] = None
    taobao_related_id: Optional[str] = None
    taobao_user_id: Optional[str] = None
