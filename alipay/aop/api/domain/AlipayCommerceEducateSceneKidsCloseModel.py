#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateSceneKidsCloseModel(AlipayModel):
    biz_code: Optional[str] = None
    ext_info: Optional[str] = None
    invoke_id: Optional[str] = None
    memo: Optional[str] = None
    open_id: Optional[str] = None
    parent_open_id: Optional[str] = None
    parent_uid: Optional[str] = None
    school_stdcode: Optional[str] = None
    sub_biz_code: Optional[str] = None
    user_id: Optional[str] = None
