#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreativeDeleteFailDetail import CreativeDeleteFailDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenDeleteCreativeResponse(AlipayModel):
    creative_fail_detail_list: Optional[List[CreativeDeleteFailDetail]] = None
    creative_outer_id_success_list: Optional[str] = None
