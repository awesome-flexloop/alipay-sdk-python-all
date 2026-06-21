#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderGroupmealOpenauthCancelModel(AlipayModel):
    logic_group_id: Optional[str] = None
    open_id_list: Optional[str] = None
    uid_list: Optional[str] = None
