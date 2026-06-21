#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentCommercialStoreCreateModel(AlipayModel):
    access_code: Optional[str] = None
    access_model: Optional[str] = None
    name: Optional[str] = None
    owner_oid: Optional[str] = None
    owner_pid: Optional[str] = None
    owner_type: Optional[str] = None
    public_id: Optional[str] = None
    store_biz_id: Optional[str] = None
    sub_type: Optional[str] = None
    type: Optional[str] = None
