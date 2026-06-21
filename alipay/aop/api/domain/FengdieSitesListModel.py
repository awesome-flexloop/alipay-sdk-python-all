#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FengdieSitesOwner import FengdieSitesOwner
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FengdieSitesListModel(AlipayModel):
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    is_online: Optional[str] = None
    offline_time: Optional[str] = None
    owner: Optional[FengdieSitesOwner] = None
    status: Optional[str] = None
    template_name: Optional[str] = None
    template_version: Optional[str] = None
    title: Optional[str] = None
