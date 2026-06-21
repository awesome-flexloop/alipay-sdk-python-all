#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiSelleradmitRealtimeCertifyModel(AlipayModel):
    alipay_id: Optional[str] = None
    from_app: Optional[str] = None
    industry: Optional[str] = None
    main_category: Optional[str] = None
    platform: Optional[str] = None
    seller_admit_scene: Optional[str] = None
    seller_id: Optional[str] = None
