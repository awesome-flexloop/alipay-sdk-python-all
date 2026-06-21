#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MorphoUser import MorphoUser
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MorphoTemplateItem(AlipayModel):
    gmt_modified: Optional[str] = None
    name: Optional[str] = None
    owner: Optional[MorphoUser] = None
    snapshot: Optional[str] = None
    summary: Optional[str] = None
    template_version: Optional[str] = None
    title: Optional[str] = None
