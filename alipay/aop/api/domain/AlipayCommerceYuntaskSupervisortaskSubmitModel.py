#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceYuntaskSupervisortaskSubmitModel(AlipayModel):
    phone_num: Optional[str] = None
    pic_url: Optional[str] = None
    shop_id: Optional[str] = None
    supervisor_id: Optional[str] = None
    task_instance_id: Optional[str] = None
