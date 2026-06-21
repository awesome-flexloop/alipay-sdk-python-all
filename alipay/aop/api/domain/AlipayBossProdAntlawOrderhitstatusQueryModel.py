#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlawOrderhitstatusQueryModel(AlipayModel):
    request_app_name: Optional[str] = None
    request_biz_num: Optional[str] = None
    request_hash_value: Optional[str] = None
    request_time_stamp: Optional[str] = None
