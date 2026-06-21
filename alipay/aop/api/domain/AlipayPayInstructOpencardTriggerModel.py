#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Params import Params
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayInstructOpencardTriggerModel(AlipayModel):
    bpaas_ipc_timeout: Optional[str] = None
    operate_type: Optional[str] = None
    page: Optional[str] = None
    params: Optional[Params] = None
    pos_id: Optional[str] = None
