#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishCookCateTopInfo(AlipayModel):
    catetory_id: Optional[str] = None
    cook_id: Optional[str] = None
    create_user: Optional[str] = None
    oper_type: Optional[str] = None
    update_user: Optional[str] = None
