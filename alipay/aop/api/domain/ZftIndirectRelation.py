#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZftIndirectRelation(AlipayModel):
    memo: Optional[str] = None
    relation_openid: Optional[str] = None
    relation_uid: Optional[str] = None
    sign_confirm: Optional[str] = None
    status: Optional[str] = None
    sub_confirm: Optional[str] = None
