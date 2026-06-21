#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateManagerInfoModifyModel(AlipayModel):
    inst_id: Optional[str] = None
    manager_id: Optional[str] = None
    mobile: Optional[str] = None
    node_id_list: Optional[str] = None
    place_id_list: Optional[str] = None
