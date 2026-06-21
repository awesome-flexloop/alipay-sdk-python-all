#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAccountBindingSyncModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    create_time: Optional[str] = None
    data_version: Optional[str] = None
    havana_user_id: Optional[str] = None
    modify_time: Optional[str] = None
    open_id: Optional[str] = None
    realm: Optional[str] = None
    status: Optional[str] = None
