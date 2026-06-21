#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossBaseFrastressQuerybusinessdomainQueryModel(AlipayModel):
    need_child_domain: Optional[str] = None
    node_id: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    tree_id: Optional[str] = None
    user_id: Optional[str] = None
    view: Optional[str] = None
