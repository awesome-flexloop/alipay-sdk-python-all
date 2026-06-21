#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EntityStatus(AlipayModel):
    android_can_borrow: Optional[str] = None
    android_can_borrow_cnt: Optional[str] = None
    can_borrow: Optional[str] = None
    can_borrow_cnt: Optional[str] = None
    can_restore: Optional[str] = None
    can_restore_cnt: Optional[str] = None
    ios_can_borrow: Optional[str] = None
    ios_can_borrow_cnt: Optional[str] = None
    is_opening: Optional[str] = None
    typec_can_borrow: Optional[str] = None
    typec_can_borrow_cnt: Optional[str] = None
