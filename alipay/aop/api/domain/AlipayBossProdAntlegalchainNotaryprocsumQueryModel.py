#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlegalchainNotaryprocsumQueryModel(AlipayModel):
    bas_data_id: Optional[str] = None
    request_app_name: Optional[str] = None
    request_time_stamp: Optional[str] = None
    request_token: Optional[str] = None
