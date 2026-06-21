#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CommonTextReq import CommonTextReq
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreateTextRequest(AlipayModel):
    common_text_list: Optional[List[CommonTextReq]] = None
    publish_flag: Optional[str] = None
    work_id: Optional[str] = None
