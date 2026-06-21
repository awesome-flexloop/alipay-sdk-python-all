#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OrderSubmitContent import OrderSubmitContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TechriskInnovateSalesgptOrderModifyModel(AlipayModel):
    content: Optional[OrderSubmitContent] = None
    method_name: Optional[str] = None
    user_id: Optional[str] = None
