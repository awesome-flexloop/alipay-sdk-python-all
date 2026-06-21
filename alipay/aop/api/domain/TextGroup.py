#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TextSource import TextSource
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TextGroup(AlipayModel):
    discount_text: Optional[TextSource] = None
    main_text_list: Optional[List[TextSource]] = None
    sub_text_list: Optional[List[TextSource]] = None
