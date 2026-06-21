#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.NPromoSubActivity import NPromoSubActivity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NPromoActivity(AlipayModel):
    activity_desc: Optional[str] = None
    activity_dvc_sn: Optional[str] = None
    activity_id: Optional[str] = None
    activity_type: Optional[str] = None
    create_time: Optional[str] = None
    effect_time: Optional[str] = None
    end_time: Optional[str] = None
    ignore_date: Optional[str] = None
    status: Optional[str] = None
    sub_activity_lists: Optional[List[NPromoSubActivity]] = None
