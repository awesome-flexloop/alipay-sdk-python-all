#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OperatorInfoModel(AlipayModel):
    cid: Optional[str] = None
    email: Optional[str] = None
    job_id: Optional[str] = None
    job_tree: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    nick_name: Optional[str] = None
    operator_id: Optional[str] = None
    operator_type: Optional[str] = None
    role_id: Optional[str] = None
    role_name: Optional[str] = None
    shop_ids: Optional[str] = None
    status: Optional[str] = None
