#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIsresourceEnterpriseuserAuthModel(AlipayModel):
    auth_account: Optional[str] = None
    auth_channel: Optional[str] = None
    tnt_inst_id: Optional[str] = None
