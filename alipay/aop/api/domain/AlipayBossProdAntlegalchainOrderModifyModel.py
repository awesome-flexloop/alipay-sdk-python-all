#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlegalchainOrderModifyModel(AlipayModel):
    bas_data_id: Optional[str] = None
    biz_unique_id: Optional[str] = None
    corp_code: Optional[str] = None
    corp_name: Optional[str] = None
    email: Optional[str] = None
    op_reason: Optional[str] = None
    op_type: Optional[str] = None
    request_app_name: Optional[str] = None
    request_time_stamp: Optional[str] = None
    request_token: Optional[str] = None
    user_id: Optional[str] = None
