#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateRosterInfoTransferModel(AlipayModel):
    inst_id: Optional[str] = None
    node_id: Optional[str] = None
    roster_id_list: Optional[str] = None
