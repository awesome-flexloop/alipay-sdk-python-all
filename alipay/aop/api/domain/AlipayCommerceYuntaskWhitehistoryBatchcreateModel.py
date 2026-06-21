#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.YunTaskWhiteUserDTO import YunTaskWhiteUserDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceYuntaskWhitehistoryBatchcreateModel(AlipayModel):
    operate_open_id: Optional[str] = None
    operate_user_id: Optional[str] = None
    task_template_id: Optional[str] = None
    white_list: Optional[List[YunTaskWhiteUserDTO]] = None
