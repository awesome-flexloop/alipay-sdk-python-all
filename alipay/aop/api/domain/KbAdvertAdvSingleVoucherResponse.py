#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbAdvertAdvContent import KbAdvertAdvContent
from alipay.aop.api.domain.KbAdvertAdvContentResponse import KbAdvertAdvContentResponse
from alipay.aop.api.domain.KbAdvertSubjectVoucherResponse import KbAdvertSubjectVoucherResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbAdvertAdvSingleVoucherResponse(AlipayModel):
    adv_content_list: Optional[List[KbAdvertAdvContentResponse]] = None
    content: Optional[KbAdvertAdvContent] = None
    voucher: Optional[KbAdvertSubjectVoucherResponse] = None
