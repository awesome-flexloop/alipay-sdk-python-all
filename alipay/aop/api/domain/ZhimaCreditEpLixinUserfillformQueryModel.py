#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpLixinUserfillformQueryModel(AlipayModel):
    end_time: Optional[str] = None
    form_id: Optional[str] = None
    open_id_list: Optional[str] = None
    page_index: Optional[str] = None
    page_size: Optional[str] = None
    start_time: Optional[str] = None
    user_id_list: Optional[str] = None
